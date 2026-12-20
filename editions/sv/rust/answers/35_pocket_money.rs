struct Konto {
    agare: String,
    saldo: i32,
    historik: Vec<i32>,
}

fn bokfor(konto: Konto, andring: i32) -> Konto {
    let mut kort = konto;
    kort.saldo += andring;
    kort.historik.push(andring);
    kort
}

fn main() {
    let mut konto = Konto {
        agare: String::from("Oskar"),
        saldo: 500,
        historik: Vec::new(),
    };
    konto = bokfor(konto, 200);
    konto = bokfor(konto, -150);
    konto = bokfor(konto, -80);
    konto = bokfor(konto, 200);
    konto = bokfor(konto, -320);

    println!("{}s konto, startade med 500 c",
        konto.agare);
    let mut spenderat = 0;
    let mut storst = 0;
    for i in 0..konto.historik.len() {
        let andring = konto.historik[i];
        if andring >= 0 {
            println!("{}. in {} c", i + 1, andring);
        } else {
            println!("{}. ut {} c", i + 1, -andring);
            spenderat -= andring;
            if -andring > storst {
                storst = -andring;
            }
        }
    }
    println!(
        "Spenderat: {spenderat} c, störst: {storst} c"
    );
    println!("Saldo: {} c", konto.saldo);
}
