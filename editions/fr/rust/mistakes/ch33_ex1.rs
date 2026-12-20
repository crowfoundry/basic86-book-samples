fn main() {
    let r;
    {
        let note =
            String::from("De retour à six heures");
        r = &note;
    }
    println!("{r}");
}
