fn main() {
    let becher = 8;
    let preis = 60;
    let becherpreis = 5;
    let einnahmen = becher * preis;
    let ausgaben = becher * becherpreis;
    let gewinn = einnahmen - ausgaben;
    println!("Einnahmen {}, Ausgaben {}, Gewinn {}",
        einnahmen, ausgaben, gewinn);
}
