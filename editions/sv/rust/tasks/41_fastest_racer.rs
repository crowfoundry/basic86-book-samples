// UPPGIFT: Tävling vid tangentbordet
// POÄNG: 25
// BOK: 33
// MÅL: Fyra klubbmedlemmar tävlar i snabbskrivning. Varje omgång tar en
// minut. Resultatet är antalet ord som deltagaren hann skriva på den
// minuten. Skriv snabbare<'a>(a, b) -> &'a Deltagare som väljer den som
// skrev flest ord på tre omgångar. Låt den första vinna vid lika
// resultat. Kör två semifinaler och en final. Skriv ut varje vinnare och
// totalsumman.
// FÖRVÄNTAT:
// Semifinal 1: Gus (143)
// Semifinal 2: Pia (144)
// Mästare: Pia med 144 ord
// SLUT
struct Deltagare {
    namn: String,
    poanglista: Vec<u32>,
}

fn totalt(deltagare: &Deltagare) -> u32 {
    let mut summa = 0;
    for s in &deltagare.poanglista {
        summa += *s;
    }
    summa
}

// TODO: fn snabbare<'a>(a: &'a Deltagare, b: &'a Deltagare) -> &'a Deltagare

fn main() {
    let lina = Deltagare { namn: String::from("Lina"), poanglista: vec![41, 47, 52] };
    let gus = Deltagare { namn: String::from("Gus"), poanglista: vec![50, 44, 49] };
    let pia = Deltagare { namn: String::from("Pia"), poanglista: vec![38, 55, 51] };
    let benny = Deltagare { namn: String::from("Benny"), poanglista: vec![60, 30, 45] };
    println!("{} {} {} {}", totalt(&lina), totalt(&gus), totalt(&pia), totalt(&benny));
    println!("{} {} {} {}", lina.namn, gus.namn, pia.namn, benny.namn);
}
