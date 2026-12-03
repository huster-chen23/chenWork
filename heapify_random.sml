use "heapify_solution.sml";

fun split []  = ([], [])
  | split [x] = ([], [x])
  | split (x::y::L) =
      let val (A, B) = split L in (x::A, y::B) end;

fun listToTree ([] : int list) : tree = Empty
  | listToTree (x::l) =
      let val (l1, l2) = split l
      in Br(listToTree l1, x, listToTree l2) end;

fun trav (Br(t1, a, t2)) = trav t1 @ (a :: trav t2)
  | trav Empty = [];

fun insSort [] = []
  | insSort (x :: xs) =
      let fun ins ([] , acc) = rev (x :: acc)
            | ins (y :: ys, acc) = if x <= y then rev acc @ (x :: y :: ys) else ins (ys, y :: acc)
      in ins (insSort xs, []) end;

fun isHeap Empty = true
  | isHeap (Br(l, x, r)) =
      (case l of Empty => true | Br(_, y, _) => x <= y)
      andalso (case r of Empty => true | Br(_, z, _) => x <= z)
      andalso isHeap l andalso isHeap r;

fun depth Empty = 0
  | depth (Br(l, _, r)) = 1 + Int.max (depth l, depth r);

(* simple LCG: keeps products inside 63-bit ints *)
fun randList (0, _) = []
  | randList (n, seed) =
      let val s = (seed * 25214903917 + 11) mod 281474976710656
      in Int.fromLarge (s mod 1000000) :: randList (n - 1, s) end;

(* also check: the root of the result is the minimum of the input *)
fun minOf [] = Option.NONE
  | minOf (x :: xs) = SOME (foldl Int.min x xs);

fun check (n, seed) =
  let
    val L = randList (n, seed)
    val h = heapify (listToTree L)
    val ok = isHeap h andalso insSort (trav h) = insSort L
             andalso (case h of Empty => n = 0
                             | Br(_, x, _) => SOME x = minOf L)
  in
    print ("n = " ^ Int.toString n ^ ", seed = " ^ IntInf.toString seed
           ^ ", depth = " ^ Int.toString (depth h)
           ^ ", min at root = " ^ Bool.toString (case h of Empty => true | Br(_, x, _) => SOME x = minOf L)
           ^ ", PASS = " ^ Bool.toString ok ^ "\n");
    ok
  end;

val cases = [(1, 7), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7), (8, 7), (31, 7),
             (100, 1), (100, 2), (100, 3), (1000, 42), (1000, 99), (1023, 5), (1024, 5),
             (5000, 3), (10000, 11), (65535, 13), (65536, 13), (100000, 17)];
val results = map check (map (fn (n, s) => (n, IntInf.fromInt s)) cases);
val _ = print ("\nALL PASS = " ^ Bool.toString (List.all (fn b => b) results)
               ^ "  (" ^ Int.toString (length results) ^ " cases)\n");
