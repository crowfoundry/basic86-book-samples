let b = a;              // a String, Vec or struct moves:
                        // a is empty now
let b = a.clone();      // a real copy
fn look(x: &String) { } // borrow to read:   look(&a)
fn edit(x: &mut u32) {  // borrow to change: edit(&mut n)
    *x += 1;
}
for x in &list { }      // walk a list by borrowing;
                        // *x is the value
fn longer<'a>(a: &'a str, b: &'a str) -> &'a str { a }
