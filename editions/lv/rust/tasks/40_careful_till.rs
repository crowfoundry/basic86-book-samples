// UZDEVUMS: Uzmanīgā kase
// PUNKTI: 30
// GRĀMATA: 32
// MĒRĶIS: Nolasi sešas rindas. Katru pārvērt ar parse::<u32>() un izmanto match:
// labās cenas pieliec Vec sarakstam, bet par sliktajām rindām paziņo un
// pasaki iemeslu. Tad izvadi cenu skaitu un kopsummu, un dārgāko cenu no
// funkcijas, kas atdod Option<u32>. TESTĒT izmanto savu ievadi.
// IEVADE:
// 120
// 8O
// 240
//
// -5
// 99
// BEIGAS
// SAGAIDĀMS:
// 2. rinda: "8O" nav cena (invalid digit found in string)
// 4. rinda: "" nav cena (cannot parse integer from empty string)
// 5. rinda: "-5" nav cena (invalid digit found in string)
// Cenu skaits: 3, kopā 459 c
// Dārgākā: 240 c
// BEIGAS
use std::io;

// TODO: fn dargakais(cenas: &Vec<u32>) -> Option<u32>

fn main() {
    let mut cenas: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut rindina = String::new();
        io::stdin().read_line(&mut rindina).unwrap();
        let p: u32 = rindina.trim().parse().unwrap(); // TODO: match unwrap vietā
        println!("{n}. rinda: {p}");
        cenas.push(p);
    }
    println!("Cenu skaits: {}", cenas.len());
}
