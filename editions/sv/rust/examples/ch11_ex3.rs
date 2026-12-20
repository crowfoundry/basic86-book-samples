fn main() {
    let muggar = 8;
    let pris = 60;
    let muggpris = 5;
    let intakter = muggar * pris;
    let kostnader = muggar * muggpris;
    let vinst = intakter - kostnader;
    println!("Intäkter {}, kostnader {}, vinst {}",
        intakter, kostnader, vinst);
}
