fn main() {
    let r;
    {
        let anteckning =
            String::from("Tillbaka klockan sex");
        r = &anteckning;
    }
    println!("{r}");
}
