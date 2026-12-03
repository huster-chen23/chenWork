(* 选做题1：数制转换  解法
   约定：int list 中最低位放在表头，与题目给出的例子一致：
        1100(2) = [0,0,1,1]      54(10) = [4,5]      base2ToInt [0,1] = 2 *)

(* toInt : int -> int list -> int
   toInt b L evaluates a base-b number written as an int list.
   The i-th element (counting from 1) is the coefficient of b^(i-1), so the
   value is  sum_i b^(i-1) * d_i.  p keeps the current power b^(i-1).
   The last digit is handled without computing the next power, so that a
   value equal to Int.maxInt does not overflow on a useless multiplication. *)
fun toInt b L =
  let fun go ([], _, acc) = acc
        | go ([d], p, acc) = acc + p * d
        | go (d :: ds, p, acc) = go (ds, p * b, acc + p * d)
  in go (L, 1, 0) end;

(* toBase : int -> int -> int list
   toBase b n writes n in base b, least significant digit first.
   n mod b is the lowest digit and n div b is the remaining number, so the
   head of the result is n mod b and the tail is toBase b (n div b).
   n = 0 is written as [0]; the recursion stops as soon as the number
   drops to 0, so there are no leading (i.e. high-end) zeros. *)
fun toBase b n =
  if n = 0 then [0]
  else
    let fun go 0 = []
          | go m = (m mod b) :: go (m div b)
    in go n end;

(* convert : int * int -> int list -> int list
   Convert a base-b1 representation into a base-b2 one:
   first evaluate it as an integer, then write it out in base b2. *)
fun convert (b1, b2) L = toBase b2 (toInt b1 L);
