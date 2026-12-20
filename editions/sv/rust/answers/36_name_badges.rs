fn bricka(namn: String) -> String {
    let mut kort = String::from("*** ");
    kort.push_str(&namn);
    kort.push_str(" ***");
    kort
}

fn main() {
    let forsta = String::from("Laura");
    let andra = String::from("Oskar");
    let kort1 = bricka(forsta.clone());
    let kort2 = bricka(andra);
    println!("{kort1}");
    println!("{kort2}");
    println!("Lauras namn finns kvar: {forsta}");
    let forvarare = kort2;
    println!("Klubben förvarar: {forvarare}");
}
