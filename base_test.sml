(* 选做题1：数制转换
   toInt   : int -> int list -> int      b 进制 int list -> 整数
   toBase  : int -> int -> int list      整数 -> b 进制 int list
   convert : int * int -> int list -> int list
*)
use "base_solution.sml";

(* ---- test helpers ---- *)
fun ints l = "[" ^ String.concatWith "," (map Int.toString l) ^ "]";
fun str x = Int.toString x;

fun show name (actual, expected) =
  let
    val pass = actual = expected
  in
    print ((if pass then "PASS  " else "FAIL  ") ^ name ^ "  ->  " ^ actual
           ^ (if pass then "" else "   (expected " ^ expected ^ ")") ^ "\n")
  end;

(* (1) toInt   -- least significant digit first, as in the assignment:
       1100(2) = [0,0,1,1],  54(10) = [4,5],  base2ToInt [0,1] = 2 *)
val _ = show "toInt 2 [0,1]          " (str (toInt 2 [0,1]), "2");
val _ = show "toInt 10 [4,5]         " (str (toInt 10 [4,5]), "54");
val _ = show "toInt 2 [0,0,1,1]      " (str (toInt 2 [0,0,1,1]), "12");
val _ = show "toInt 5 [2,3,1]        " (str (toInt 5 [2,3,1]), "42");
val _ = show "toInt 16 [10,2]        " (str (toInt 16 [10,2]), "42");
val _ = show "toInt 7 [0]            " (str (toInt 7 [0]), "0");
val _ = show "toInt 7 []             " (str (toInt 7 []), "0");
val _ = show "toInt 3 [1,2,0,2,1]    " (str (toInt 3 [1,2,0,2,1]), "142");

(* (2) toBase *)
val _ = show "toBase 2 2             " (ints (toBase 2 2), "[0,1]");
val _ = show "toBase 10 54           " (ints (toBase 10 54), "[4,5]");
val _ = show "toBase 5 42            " (ints (toBase 5 42), "[2,3,1]");
val _ = show "toBase 2 0             " (ints (toBase 2 0), "[0]");
val _ = show "toBase 2 1             " (ints (toBase 2 1), "[1]");
val _ = show "toBase 2 12            " (ints (toBase 2 12), "[0,0,1,1]");
val _ = show "toBase 16 255          " (ints (toBase 16 255), "[15,15]");

(* (3) convert *)
val base2ToInt = toInt 2;
val _ = show "base2ToInt [0,1]       " (str (base2ToInt [0,1]), "2");
val _ = show "convert (2,10) [0,0,1,1]" (ints (convert (2, 10) [0,0,1,1]), "[2,1]");
val _ = show "convert (10,2) [4,5]   " (ints (convert (10, 2) [4,5]), "[0,1,1,0,1,1]");   (* 54 = 110110(2) *)
val _ = show "convert (5,16) [2,3,1] " (ints (convert (5, 16) [2,3,1]), "[10,2]");
val _ = show "convert (2,2) [1,0,1]  " (ints (convert (2, 2) [1,0,1]), "[1,0,1]");

(* round trip on random values:  toBase b (toInt b L) has the same value back *)
fun randList (0, _) = []
  | randList (n, seed) =
      let val s = (seed * 25214903917 + 11) mod 281474976710656
      in Int.fromLarge (s mod 1000000) :: randList (n - 1, s) end;

fun roundTrip (b, n) =
  let val digits = toBase b n in toInt b digits = n end;

val bases = [2, 3, 5, 7, 8, 10, 16, 36, 62];
val samples = randList (200, 12345);
val results = List.concat (map (fn b => map (fn n => roundTrip (b, n)) samples) bases);
val _ = print ("\nround-trip toBase/toInt over " ^ Int.toString (length results)
               ^ " (base, value) pairs: ALL = " ^ Bool.toString (List.all (fn x => x) results) ^ "\n");

(* the required law:  toInt b2 (convert (b1, b2) L) = toInt b1 L *)
fun law (b1, b2, L) = toInt b2 (convert (b1, b2) L) = toInt b1 L;
val lawOK = List.all (fn x => x)
  [ law (2, 10, [0,0,1,1]), law (10, 2, [4,5]), law (16, 8, [15,15,1]),
    law (36, 7, [35,0,1]), law (7, 2, []), law (3, 5, [0,0,1]) ];
val _ = print ("law toInt b2 (convert (b1,b2) L) = toInt b1 L : ALL = " ^ Bool.toString lawOK ^ "\n");
