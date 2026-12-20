// UZDEVUMS: Ātrrakstīšanas sacensības
// PUNKTI: 25
// GRĀMATA: 33
// MĒRĶIS: Četri pulciņa dalībnieki sacenšas ātrrakstīšanā. Katra no trim kārtām
// ilgst vienu minūti. Skaita šajā minūtē uzrakstītos vārdus. Uzraksti
// funkciju atrakais<'a>(a, b) -> &'a Sacensibnieks. Tai jāatdod
// dalībnieks ar lielāko vārdu kopsummu, bet neizšķirta rezultāta
// gadījumā — pirmais. Izspēlē divus pusfinālus un finālu. Izvadi katru
// uzvarētāju un viņa rezultātu.
// SAGAIDĀMS:
// 1. pusfināls: Guss (143)
// 2. pusfināls: Pija (144)
// Finālu uzvar: Pija ar 144 vārdiem
// BEIGAS
struct Sacensibnieks {
    vards: String,
    rezultati: Vec<u32>,
}

fn kopa(sacensibnieks: &Sacensibnieks) -> u32 {
    let mut summa = 0;
    for s in &sacensibnieks.rezultati {
        summa += *s;
    }
    summa
}

// TODO: fn atrakais<'a>(a: &'a Sacensibnieks, b: &'a Sacensibnieks) -> &'a Sacensibnieks

fn main() {
    let lina = Sacensibnieks { vards: String::from("Līna"), rezultati: vec![41, 47, 52] };
    let guss = Sacensibnieks { vards: String::from("Guss"), rezultati: vec![50, 44, 49] };
    let pija = Sacensibnieks { vards: String::from("Pija"), rezultati: vec![38, 55, 51] };
    let benijs = Sacensibnieks { vards: String::from("Benijs"), rezultati: vec![60, 30, 45] };
    println!("{} {} {} {}", kopa(&lina), kopa(&guss), kopa(&pija), kopa(&benijs));
    println!("{} {} {} {}", lina.vards, guss.vards, pija.vards, benijs.vards);
}
