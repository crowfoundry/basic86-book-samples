use std::io;

fn dargakais(cenas: &Vec<u32>) -> Option<u32> {
    if cenas.is_empty() {
        return None;
    }
    let mut augstakais = cenas[0];
    for p in cenas {
        if *p > augstakais {
            augstakais = *p;
        }
    }
    Some(augstakais)
}

fn main() {
    let mut cenas: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut rindina = String::new();
        io::stdin().read_line(&mut rindina).unwrap();
        match rindina.trim().parse::<u32>() {
            Ok(p) => cenas.push(p),
            Err(e) => {
                let nederigs = rindina.trim();
                print!("{n}. rinda: \"{nederigs}\" ");
                println!("nav cena ({e})");
            }
        }
    }
    let mut kopa = 0;
    for p in &cenas {
        kopa += *p;
    }
    let skaits = cenas.len();
    println!("Cenu skaits: {skaits}, kopā {kopa} c");
    match dargakais(&cenas) {
        Some(p) => println!("Dārgākā: {p} c"),
        None => println!("Nav nevienas cenas"),
    }
}
