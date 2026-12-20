liste[0]                    // la première valeur
liste[liste.len() - 1]      // la dernière
for i in 0..liste.len() { } // avec les positions
struct Chien { nom: String, age: u32 }
let c = Chien { nom: String::from("Option"), age: 4 };
c.age                       // un champ
texte.push_str(" encore"); texte.len();
texte.trim(); texte.chars()
io::stdin().read_line(&mut ligne).unwrap();
let n: u32 = ligne.trim().parse().unwrap();
