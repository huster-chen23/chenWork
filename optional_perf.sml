(* 性能测试：数制转换 + 成绩选拔 *)
use "base_solution.sml";

fun now () = Time.toMicroseconds (Time.now ());

fun bestOf (k, f) =
  let val t0 = now () val _ = f () val t1 = now ()
      fun go 0 acc = acc
        | go i acc = let val a = now () val _ = f () val b = now ()
                     in go (i - 1) (LargeInt.min (acc, b - a)) end
  in go (k - 1) (t1 - t0) end;

fun fmt r = Real.fmt (StringCvt.FIX (SOME 2)) r;

(* ============ 数制转换 ============
   Int 是定长整数，所以能转换的数受 Int 精度限制。
   1) 找出最大的二进制位数：2^(d-1) <= Int.maxInt
   2) 在 int 范围内，按"位数"测时间：把很多个数一起转，取平均 *)
val _ = print "\n[base conversion]\n";
val _ = print ("Int.maxInt = SOME " ^ Int.toString (valOf Int.maxInt) ^ "\n");
val _ = print ("log2(Int.maxInt) = " ^ Int.toString (IntInf.log2 (IntInf.fromInt (valOf Int.maxInt))) ^ "\n");

(* 能转换的最大二进制位数：最高的那一位是 1，其余都是 1，即 2^d - 1 <= maxInt *)
val maxDigits =
  let fun go d = let val v = IntInf.pow (2, d)
                 in if v - 1 > IntInf.fromInt (valOf Int.maxInt) then d - 1 else go (d + 1) end
  in go 1 end;
val _ = print ("longest base-2 digit list toInt can handle: " ^ Int.toString maxDigits ^ " digits\n");
val _ = print ("toInt 2 of that list = " ^ Int.toString (toInt 2 (List.tabulate (maxDigits, fn _ => 1))) ^ "\n");

(* 在 int 范围内：把 m 个数（每个 d 位）一起转换，时间取平均 *)
fun digits b n seed =
  let fun go (0, _, acc) = acc
        | go (1, s, acc) = (1 + IntInf.toInt (s mod (IntInf.fromInt (b - 1)))) :: acc
        | go (i, s : IntInf.int, acc) =
            let val s' = (s * 25214903917 + 11) mod 281474976710656
            in go (i - 1, s', IntInf.toInt (s' mod (IntInf.fromInt b)) :: acc) end
  in go (n, IntInf.fromInt seed, []) end;

val m = 20000;
fun rowB d =
  let val ds = List.tabulate (m, fn i => digits 2 d (i + 1))
      val us = bestOf (3, fn () => ignore (map (convert (2, 10)) ds))
      val rf = Real.fromInt
      val perConvert = rf (LargeInt.toInt us) / rf m
  in print ("digits = " ^ Int.toString d ^ "\t time per convert = " ^ fmt perConvert ^ " us\n") end;
val _ = print ("converting " ^ Int.toString m ^ " base-2 numbers to base 10:\n");
val _ = rowB 8; val _ = rowB 16; val _ = rowB 32; val _ = rowB maxDigits;

(* ============ 成绩选拔 ============ *)
use "selection_solution.sml";

fun randReal (seed, _) =
  let val s = (seed * 25214903917 + 11) mod 281474976710656
  in (s, Real.fromLargeInt (s mod 100001) / 1000.0) end;

(* n 个学生，分到 k 个班，成绩 0.0 ~ 100.0 *)
fun makeStudents (n, k) =
  let fun go (0, _, acc) = acc
        | go (i, s, acc) =
            let val (s', r) = randReal (s, 0)
              val id = StringCvt.padLeft #"0" 10 (Int.toString i)
            in go (i - 1, s', {class = "C" ^ StringCvt.padLeft #"0" 6 (Int.toString (i mod k)),
                               id = id, name = "s" ^ id, score = r} :: acc) end
  in go (n, IntInf.fromInt 7, []) end;

val _ = print "\n[selection] ratio 0.3, class size = 100 (n / 100 classes)\n";
val _ = print "n (students)\tclasses\ttime (ms)\ttime/n (ns)\n";
fun rowS n =
  let val k = n div 100
      val st = makeStudents (n, k)
      val us = bestOf (3, fn () => selection 0.3 st)
      val rf = Real.fromInt
  in print (Int.toString n ^ "\t" ^ Int.toString k ^ "\t"
            ^ fmt (rf (LargeInt.toInt us) / 1000.0) ^ "\t"
            ^ fmt (rf (LargeInt.toInt us) * 1000.0 / rf n) ^ "\n") end;
val _ = rowS 10000; val _ = rowS 20000; val _ = rowS 50000; val _ = rowS 100000; val _ = rowS 200000; val _ = rowS 400000;

(* 班数固定，每个班越来越大：排序是插入排序，班内 O(s^2) *)
val _ = print "\n[selection] ratio 0.3, 10 classes, class size s grows\n";
val _ = print "s (per class)\tn (students)\ttime (ms)\ttime/s^2 (ns)\n";
fun rowS2 s =
  let val n = 10 * s
      val st = makeStudents (n, 10)
      val us = bestOf (3, fn () => selection 0.3 st)
      val rf = Real.fromInt
  in print (Int.toString s ^ "\t" ^ Int.toString n ^ "\t"
            ^ fmt (rf (LargeInt.toInt us) / 1000.0) ^ "\t"
            ^ fmt (rf (LargeInt.toInt us) * 1000.0 / (rf s * rf s)) ^ "\n") end;
val _ = rowS2 200; val _ = rowS2 400; val _ = rowS2 800; val _ = rowS2 1600; val _ = rowS2 3200;
