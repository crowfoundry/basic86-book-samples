// TASK: Truth table
// POINTS: 10
// BOOK: 14
// GOAL: Print the table of && and || for every pair of true and false, lined
// up like the expected output.
// EXPECT:
// a     b     and   or
// true  true  true  true
// true  false false  true
// false true  false  true
// false false false  false
// END
fn main() {
    let t = true;
    let f = false;
    println!("a     b     and   or");
    println!("{t}  {t}  {}  {}", t && t, t || t);
    // TODO: the other three rows.
    println!("{f}", );
}
