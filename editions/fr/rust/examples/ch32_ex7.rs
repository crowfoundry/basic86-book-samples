fn partager(
    tous: i32, chiens: i32,
) -> Result<i32, String> {
    if chiens == 0 {
        let pourquoi = "aucun chien pour partager";
        return Err(String::from(pourquoi));
    }
    Ok(tous / chiens)
}

fn main() {
    match partager(12, 3) {
        Ok(chacun) => println!("{chacun} par chien."),
        Err(pourquoi) => println!("Non : {pourquoi}."),
    }
    match partager(12, 0) {
        Ok(chacun) => println!("{chacun} par chien."),
        Err(pourquoi) => println!("Non : {pourquoi}."),
    }
}
