let b = a;              // String, Vec vai struktūra
                        // pāriet citam: a tagad tukšs
let b = a.clone();      // īsta kopija
fn skatities(x: &String) { } // aizņemas lasīšanai:
                             //   skatities(&a)
fn labot(x: &mut u32) {      // aizņemas mainīšanai:
    *x += 1;                 //   labot(&mut n)
}
for x in &saraksts { }  // iet pa sarakstu aizņemoties;
                        // *x ir vērtība
fn garakais<'a>(a: &'a str, b: &'a str) -> &'a str { a }
