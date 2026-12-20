use std::io;

fn dyrast(priser: &Vec<u32>) -> Option<u32> {
    if priser.is_empty() {
        return None;
    }
    let mut hogsta = priser[0];
    for p in priser {
        if *p > hogsta {
            hogsta = *p;
        }
    }
    Some(hogsta)
}

fn main() {
    let mut priser: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut textrad = String::new();
        io::stdin().read_line(&mut textrad).unwrap();
        match textrad.trim().parse::<u32>() {
            Ok(p) => priser.push(p),
            Err(e) => {
                let felaktig = textrad.trim();
                print!("Rad {n}: \"{felaktig}\" ");
                println!("är inget pris ({e})");
            }
        }
    }
    let mut totalt = 0;
    for p in &priser {
        totalt += *p;
    }
    let antal = priser.len();
    println!("{antal} priser, totalt {totalt} c");
    match dyrast(&priser) {
        Some(p) => println!("Dyrast: {p} c"),
        None => println!("Inga priser alls"),
    }
}
