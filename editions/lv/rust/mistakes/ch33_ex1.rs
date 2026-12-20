fn main() {
    let r;
    {
        let piezime = String::from("Būšu atpakaļ sešos");
        r = &piezime;
    }
    println!("{r}");
}
