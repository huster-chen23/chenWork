use "base_solution.sml";

(* the three examples given in the assignment *)
val base2ToInt = toInt 2;
val 2 = base2ToInt [0,1];
val _ = print ("base2ToInt [0,1]              = " ^ Int.toString (base2ToInt [0,1]) ^ "\n");
val _ = print ("toInt 10 [4,5]                = " ^ Int.toString (toInt 10 [4,5]) ^ "      (54_10 = [4,5])\n");
val _ = print ("toInt 2 [0,0,1,1]             = " ^ Int.toString (toInt 2 [0,0,1,1]) ^ "     (1100_2 = [0,0,1,1])\n");

fun ints l = "[" ^ String.concatWith "," (map Int.toString l) ^ "]";
val _ = print ("toBase 2 2                    = " ^ ints (toBase 2 2) ^ "\n");
val _ = print ("toBase 10 54                  = " ^ ints (toBase 10 54) ^ "\n");
val _ = print ("toBase 5 42                   = " ^ ints (toBase 5 42) ^ "      (42_10 = 132_5)\n");
val _ = print ("toBase 16 255                 = " ^ ints (toBase 16 255) ^ "\n");
val _ = print ("convert (2,10) [0,0,1,1]      = " ^ ints (convert (2, 10) [0,0,1,1]) ^ "\n");
val _ = print ("convert (10,2) [4,5]          = " ^ ints (convert (10, 2) [4,5]) ^ "\n");
val _ = print ("convert (5,16) [2,3,1]        = " ^ ints (convert (5, 16) [2,3,1]) ^ "\n");
val _ = print ("convert (10,5) [2,4]          = " ^ ints (convert (10, 5) [2,4]) ^ "      (42_10 = 132_5)\n");

(* the law the assignment asks for: toInt b2 (convert (b1,b2) L) = toInt b1 L *)
val _ = print "\ncheck  toInt b2 (convert (b1,b2) L) = toInt b1 L\n";
fun check (b1, b2, L) =
  print ("  b1 = " ^ Int.toString b1 ^ ", b2 = " ^ Int.toString b2 ^ ", L = " ^ ints L
         ^ "  ->  " ^ Bool.toString (toInt b2 (convert (b1, b2) L) = toInt b1 L) ^ "\n");
val _ = check (2, 10, [0,0,1,1]);
val _ = check (10, 2, [4,5]);
val _ = check (16, 8, [15,15,1]);
val _ = check (7, 36, [6,0,1]);
