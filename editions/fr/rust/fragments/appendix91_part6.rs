let b = a;              // String, Vec, struct : donné,
                        // a est vide maintenant
let b = a.clone();      // une vraie copie
fn regarder(x: &String) { } // emprunter pour lire
                        //   regarder(&a)
fn modifier(x: &mut u32) {  // emprunter pour changer
    *x += 1;            //   modifier(&mut n)
}
for x in &liste { }     // parcourir en empruntant ;
                        // *x est la valeur
fn plus_long<'a>(a: &'a str, b: &'a str) -> &'a str { a }
