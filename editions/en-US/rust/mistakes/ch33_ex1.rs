fn main() {
    let r;
    {
        let note = String::from("Back at six");
        r = &note;
    }
    println!("{r}");
}
