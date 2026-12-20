fn nozimite(vards: String) -> String {
    let mut teksts = String::from("*** ");
    teksts.push_str(&vards);
    teksts.push_str(" ***");
    teksts
}

fn main() {
    let pirmais = String::from("Laura");
    let otrais = String::from("Oskars");
    let nozimite1 = nozimite(pirmais.clone());
    let nozimite2 = nozimite(otrais);
    println!("{nozimite1}");
    println!("{nozimite2}");
    println!(
        "Lauras vārds joprojām ir šeit: {pirmais}"
    );
    let glabatajs = nozimite2;
    println!("Glabā pulciņš: {glabatajs}");
}
