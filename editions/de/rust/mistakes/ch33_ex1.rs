fn main() {
    let r;
    {
        let notiz = String::from("Bin um sechs zurück");
        r = &notiz;
    }
    println!("{r}");
}
