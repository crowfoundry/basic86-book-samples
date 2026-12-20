fn main() {
    let r;
    {
        let nota = String::from("Torno alle sei");
        r = &nota;
    }
    println!("{r}");
}
