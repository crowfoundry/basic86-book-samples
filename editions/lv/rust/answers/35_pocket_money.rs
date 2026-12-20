struct Konts {
    ipasnieks: String,
    atlikums: i32,
    vesture: Vec<i32>,
}

fn pierakstit(konts: Konts, izmaina: i32) -> Konts {
    let mut kartite = konts;
    kartite.atlikums += izmaina;
    kartite.vesture.push(izmaina);
    kartite
}

fn main() {
    let mut konts = Konts {
        ipasnieks: String::from("Oskars"),
        atlikums: 500,
        vesture: Vec::new(),
    };
    konts = pierakstit(konts, 200);
    konts = pierakstit(konts, -150);
    konts = pierakstit(konts, -80);
    konts = pierakstit(konts, 200);
    konts = pierakstit(konts, -320);

    println!("Konta īpašnieks: {}, sākumā 500 c",
        konts.ipasnieks);
    let mut izterets = 0;
    let mut lielakais = 0;
    for i in 0..konts.vesture.len() {
        let izmaina = konts.vesture[i];
        if izmaina >= 0 {
            println!("{}. ienāk {} c", i + 1, izmaina);
        } else {
            println!(
                "{}. izdod {} c",
                i + 1, -izmaina,
            );
            izterets -= izmaina;
            if -izmaina > lielakais {
                lielakais = -izmaina;
            }
        }
    }
    print!("Iztērēts {izterets} c, ");
    println!("lielākais tēriņš {lielakais} c");
    println!("Atlikums: {} c", konts.atlikums);
}
