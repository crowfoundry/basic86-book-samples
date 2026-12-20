fn main() {
    let r;
    {
        let nota = String::from("Vuelvo a las seis");
        r = &nota;
    }
    println!("{r}");
}
