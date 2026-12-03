use "heapify_solution.sml";

fun split []  = ([], [])
  | split [x] = ([], [x])
  | split (x::y::L) =
      let val (A, B) = split L in (x::A, y::B) end;

fun listToTree ([] : int list) : tree = Empty
  | listToTree (x::l) =
      let val (l1, l2) = split l
      in Br(listToTree l1, x, listToTree l2) end;

fun depth Empty = 0
  | depth (Br(l, _, r)) = 1 + Int.max (depth l, depth r);

fun randList (0, _) = []
  | randList (n, seed) =
      let val s = (seed * 25214903917 + 11) mod 281474976710656
      in Int.fromLarge (s mod 1000000) :: randList (n - 1, s) end;

(* ---- instrumented copy of the solution: counts comparisons and swaps ---- *)
val compares = ref 0
val swaps    = ref 0

fun treecompare' (Empty, Empty) = EQUAL
  | treecompare' (Empty, _)     = GREATER
  | treecompare' (_, Empty)     = LESS
  | treecompare' (Br(_, x, _), Br(_, y, _)) =
      (compares := !compares + 1;
       if x < y then LESS else if x > y then GREATER else EQUAL);

fun swapDown' Empty = Empty
  | swapDown' (t as Br(t1, x, t2)) =
      let
        val (small, large) =
          case treecompare' (t1, t2) of GREATER => (t2, t1) | _ => (t1, t2)
      in
        case small of
          Empty => t
        | Br(sl, y, sr) =>
            (compares := !compares + 1;
             if x <= y then t
             else (swaps := !swaps + 1; Br(swapDown' (Br(sl, x, sr)), y, large)))
      end;

fun heapify' Empty = Empty
  | heapify' (Br(t1, x, t2)) = swapDown' (Br(heapify' t1, x, heapify' t2));

(* ---- timing ---- *)
fun now () = Time.toMicroseconds (Time.now ());

fun once (n, seed) =
  let
    val L  = randList (n, seed)
    val t0 = now ()
    val h  = heapify (listToTree L)
    val t1 = now ()
  in (t1 - t0, depth h) end;

fun bestOf (k, n, seed) =
  let
    val (us0, d0) = once (n, seed)
    fun go (0, acc) = acc
      | go (i, acc) = let val (us, _) = once (n, seed) in go (i - 1, LargeInt.min (us, acc)) end
  in (go (k - 1, us0), d0) end;

fun countOps (n, seed) =
  let
    val L = randList (n, seed)
    val _ = (compares := 0; swaps := 0; heapify' (listToTree L))
  in (!compares, !swaps) end;

fun ln2 n = Real.Math.ln (Real.fromInt n) / Real.Math.ln 2.0;

val _ = print "n\tnodes\tdepth\tlog2(n)\ttime(us)\ttime/n(ns)\tcompares\tswaps\tcompares/n\tswaps/n\n";
fun row (n, seed) =
  let
    val (us, d)      = bestOf (5, n, seed)
    val (cmp, swp)   = countOps (n, seed)
    val rf           = Real.fromInt
    fun fmt r        = Real.fmt (StringCvt.FIX (SOME 2)) r
  in
    print (Int.toString n ^ "\t" ^ Int.toString (n + 1) ^ "\t" ^ Int.toString d ^ "\t"
           ^ fmt (ln2 (n + 1)) ^ "\t" ^ LargeInt.toString us ^ "\t"
           ^ fmt (rf (LargeInt.toInt us) * 1000.0 / rf n) ^ "\t"
           ^ Int.toString cmp ^ "\t" ^ Int.toString swp ^ "\t"
           ^ fmt (rf cmp / rf n) ^ "\t" ^ fmt (rf swp / rf n) ^ "\n")
  end;

val _ = row (1000, 1);        (* warm up *)
val _ = row (1000, 1);
val _ = row (10000, 1);
val _ = row (100000, 1);
val _ = row (1000000, 1);
val _ = row (2000000, 1);
val _ = row (4000000, 1);

(* the same, for already-sorted, reverse-sorted, random and all-equal input *)
val _ = print "\n-- operation counts for n = 100000 --\n";
fun opsFor L =
  let val _ = (compares := 0; swaps := 0; heapify' (listToTree L))
  in (!compares, !swaps) end;
fun upto n = List.tabulate (n, fn i => i + 1);
fun showOps (name, L) =
  let val (cmp, swp) = opsFor L
      val n = length L
      val rf = Real.fromInt
      fun fmt r = Real.fmt (StringCvt.FIX (SOME 3)) r
  in print (name ^ ": n = " ^ Int.toString n ^ ", compares = " ^ Int.toString cmp
            ^ " (" ^ fmt (rf cmp / rf n) ^ "/n), swaps = " ^ Int.toString swp
            ^ " (" ^ fmt (rf swp / rf n) ^ "/n)\n") end;
val _ = showOps ("sorted   ", upto 100000);
val _ = showOps ("reversed ", rev (upto 100000));
val _ = showOps ("random   ", randList (100000, IntInf.fromInt 1));
val _ = showOps ("all-equal", List.tabulate (100000, fn _ => 5));
