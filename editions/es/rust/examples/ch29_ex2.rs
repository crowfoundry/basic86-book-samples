fn main() {
    let aviso =
        String::from("Club: el viernes a las seis");
    let laura_lee = &aviso;
    let oskar_lee = &aviso;
    let gus_lee = &aviso;
    println!("{laura_lee}");
    println!("{} bytes para Oskar",
        oskar_lee.len());
    println!("Gus dice: ¡{gus_lee}!");
}
