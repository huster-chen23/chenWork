(* 选做题2：成绩选拔  解法
   一个学生用记录表示：{class, id, name, score}
   selection : real -> student list -> (student list * student list) list
     每个班返回一对 (选上的学生, 落选的学生)。
   每班按比例选拔，人数向上取整；与选拔最低分并列的学生全部选上。 *)

type student = {class : string, id : string, name : string, score : real};

(* ---------- 稳定的插入排序 ----------
   less (x, y) 为真表示 x 应排在 y 前面 *)
fun insertLess less (x, []) = [x]
  | insertLess less (x, y :: ys) =
      if less (x, y) then x :: y :: ys else y :: insertLess less (x, ys);

fun sortLess less [] = []
  | sortLess less (x :: xs) = insertLess less (x, sortLess less xs);

(* ---------- 多态的归并排序：O(n log n) ----------
   mergeSort 的类型是 ('a * 'a -> bool) -> 'a list -> 'a list，
   'a 可以是任何类型，比较函数作为参数传入（高阶函数 + 多态类型）。 *)
fun mergeLess less ([], ys) = ys
  | mergeLess less (xs, []) = xs
  | mergeLess less (xs as x :: xt, ys as y :: yt) =
      if less (x, y) then x :: mergeLess less (xt, ys)
      else y :: mergeLess less (xs, yt);

(* 把列表交替分成两半 *)
fun halve ([], xs, ys) = (xs, ys)
  | halve ([x], xs, ys) = (x :: xs, ys)
  | halve (x :: y :: l, xs, ys) = halve (l, x :: xs, y :: ys);

fun mergeSort (less : 'a * 'a -> bool) ([] : 'a list) : 'a list = []
  | mergeSort less [x] = [x]
  | mergeSort less l =
      let val (a, b) = halve (l, [], [])
      in mergeLess less (mergeSort less a, mergeSort less b) end;

(* 成绩高的排前面；同分时按学号排序，使输出顺序固定。
   注意 real 不是 equality type，不能用 = 比较，要用 Real.== *)
fun byScore (s : student, t : student) =
  #score s > #score t
  orelse (Real.== (#score s, #score t) andalso #id s < #id t);

(* ---------- 按班级分组：每个班一个 (班级名, 该班学生) ----------
   先按班级名归并排序（同班的学生自然挨在一起），再线性地切成各组。
   不能用反复 List.partition 的写法：那样每分出一个班都要扫一遍剩余
   学生，班数多时代价是 O(n * 班数)。 *)
fun groupByClass ([] : student list) : (string * student list) list = []
  | groupByClass (s :: rest) =
      let
        val c = #class s
        (* split 把列表切成当前班的一段和剩下的部分 *)
        fun split ([], cur) = (rev cur, [])
          | split (all as t :: ts, cur) =
              if #class t = c then split (ts, t :: cur) else (rev cur, all)
        val (same, others) = split (rest, [s])
      in
        (c, same) :: groupByClass others
      end;

(* 分组前先按班级名排序，这样分组是一次线性扫描，输出顺序也固定 *)
fun classesOf students =
  groupByClass (mergeSort (fn (a : student, b : student) =>
                            #class a <= #class b) students);

(* ---------- 一个班的选拔 ----------
   先按成绩降序排好。名额 k = ceil(ratio * n)，向上取整。
   取前 k 名；若第 k 名之后还有与第 k 名同分的，一起选上。 *)
fun selectClass (ratio : real) (group : student list)
    : student list * student list =
  let
    val sorted = mergeSort byScore group
    val n = length sorted
    val k = Int.min (Real.ceil (ratio * Real.fromInt n), n)
    val chosen = List.take (sorted, k)          (* 前 k 名 *)
    val rest = List.drop (sorted, k)            (* 其余的 *)
    (* 第 k 名的分数就是选拔最低分；k = 0 时没有，也不补人 *)
    val cut = if k = 0 then NONE else SOME (#score (List.nth (sorted, k - 1)))
    val tied = case cut of NONE => [] | SOME v => List.filter (fn t => Real.== (#score t, v)) rest
  in
    (chosen @ tied,
     List.filter (fn t => not (List.exists (fn u => #id u = #id t) tied)) rest)
  end;

(* ---------- 主函数 ---------- *)
fun selection (ratio : real) (students : student list)
    : (student list * student list) list =
  map (fn (_, g) => selectClass ratio g) (classesOf students);

(* ---------- 进阶：CSV 文件读写 ---------- *)
fun stripEol s =
  String.translate (fn c => if c = #"\r" orelse c = #"\n" then ""
                            else String.str c) s;

(* 读 students.csv：每行 "班级,学号,姓名,成绩"；跳过空行和无法解析的行（如表头） *)
fun readStudents (file : string) : student list =
  let
    val ins = TextIO.openIn file
    fun parseScore s = StringCvt.scanString Real.scan s
    fun parse line =
      case String.fields (fn c => c = #",") (stripEol line) of
        [c, id, name, score] =>
          (case parseScore score of
             SOME r => [{class = c, id = id, name = name, score = r}]
           | NONE => [])
      | _ => []
    fun loop acc =
      case TextIO.inputLine ins of
        NONE => rev acc
      | SOME line => loop (rev (parse line) @ acc)
    val students = loop []
    val _ = TextIO.closeIn ins
  in students end;

(* ---------- 进阶：从文件读，写出两个结果文件 ----------
   total.csv  : 班级,本班选拔最低分,本班落选最高分,本班选拔人数
   stulist.csv: 班级,学号          （所有选上的学生）
   SML 源文件里只放 ASCII，中文表头用 UTF-8 字节写出来。 *)
fun utf8 (bs : int list) : string = String.concat (map (String.str o chr) bs);

val headerTotal =   (* "班级,本班选拔最低分,本班落选最高分,本班选拔人数" *)
  utf8 [231,143,173,231,186,167, 44,
        230,156,172,231,143,173,233,128,137,230,139,148,230,156,128,228,189,142,229,136,134, 44,
        230,156,172,231,143,173,232,144,189,233,128,137,230,156,128,233,171,152,229,136,134, 44,
        230,156,172,231,143,173,233,128,137,230,139,148,228,186,186,230,149,176];

val headerList =    (* "班级,学号" *)
  utf8 [231,143,173,231,186,167, 44, 229,173,166,229,143,183];

fun runSelection (ratio : real, inFile : string, totalFile : string, listFile : string)
    : (student list * student list) list =
  let
    val students = readStudents inFile
    val result = selection ratio students                (* 每个班 (选上, 落选) *)
    val groups = classesOf students                      (* 班级名，顺序与 result 一致 *)
    val outsT = TextIO.openOut totalFile
    val outsL = TextIO.openOut listFile
    val _ = TextIO.output (outsT, headerTotal ^ "\n")
    val _ = TextIO.output (outsL, headerList ^ "\n")
    (* 逐班写出：chosen 已按成绩降序，所以最后一名最低 *)
    fun go ([], []) = ()
      | go ((className, _) :: cs, (chosen, dropped) :: rs) =
          let
            (* chosen is sorted by score, so its last element has the lowest score.
               List.last returns the element directly (Poly/ML). *)
            val lowest = Real.toString (#score (List.last chosen))
            val highestDropped =
              if null dropped then "-" else Real.toString (#score (hd dropped))
          in
            TextIO.output (outsT, className ^ "," ^ lowest ^ "," ^ highestDropped ^ ","
                                  ^ Int.toString (length chosen) ^ "\n");
            app (fn s => TextIO.output (outsL, className ^ "," ^ #id s ^ "\n"))
                (mergeSort (fn (a : student, b : student) => #id a < #id b) chosen);
            go (cs, rs)
          end
      | go _ = ()
    val _ = go (groups, result)
    val _ = TextIO.closeOut outsT
    val _ = TextIO.closeOut outsL
  in result end;
