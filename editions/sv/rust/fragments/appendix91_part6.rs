let b = a;              // en String, Vec eller struct
                        // flyttas: a är tom nu
let b = a.clone();      // en riktig kopia
fn titta(x: &String) { } // låna för att läsa: titta(&a)
fn andra(x: &mut u32) {  // låna för att ändra:
    *x += 1;             //   andra(&mut n)
}
for x in &lista { }     // gå igenom en lista genom att
                        // låna; *x är värdet
fn langre<'a>(a: &'a str, b: &'a str) -> &'a str { a }
