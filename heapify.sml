 fun printInt (a:int) =
    print(Int.toString(a)^" ");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);
    
fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
	val tmp = printInt(x)
    in
	printIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);

fun split [ ]  = ([ ], [ ]) 
    | split [x] = ([ ], [x])
    | split (x::y::L) =
	let val (A, B) =split L
	in (x::A, y::B) 	
	end;

datatype tree = Empty | Br of tree * int * tree; 

fun trav(Br(t1,a,t2)) = trav(t1)@(a::trav(t2))
    |trav empty = [];


fun listToTree ([] : int list) : tree = Empty
  | listToTree (x::l) = let val (l1, l2) = split l
    	in Br(listToTree l1, x, listToTree l2)
  end;


(*begin*)

fun treecompare (Empty, Empty) = EQUAL
  | treecompare (Empty, _)     = GREATER
  | treecompare (_, Empty)     = LESS
  | treecompare (Br(_, x, _), Br(_, y, _)) =
      if x < y then LESS else if x > y then GREATER else EQUAL;

fun swapDown Empty = Empty
  | swapDown (t as Br(t1, x, t2)) =
      let
	val (small, large) =
	  case treecompare (t1, t2) of
	    GREATER => (t2, t1)
	  | _       => (t1, t2)
      in
	case small of
	  Empty => t
	| Br(sl, y, sr) =>
	    if x <= y then t
	    else Br(swapDown (Br(sl, x, sr)), y, large)
      end;

fun heapify Empty = Empty
  | heapify (Br(t1, x, t2)) = swapDown (Br(heapify t1, x, heapify t2));

(*end*)

val L = getIntList(7);
printIntList (trav(heapify(listToTree L)));
