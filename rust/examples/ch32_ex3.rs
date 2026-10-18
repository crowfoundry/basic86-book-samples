enum Payment {
    Cents(u32),
    Button,
}

fn describe(p: Payment) {
    match p {
        Payment::Cents(n) if n >= 100 => {
            println!("{n} c: a big coin!");
        }
        Payment::Cents(n) => println!("{n} c"),
        Payment::Button => println!("A button!"),
    }
}

fn main() {
    describe(Payment::Cents(20));
    describe(Payment::Button);
    describe(Payment::Cents(200));
}
