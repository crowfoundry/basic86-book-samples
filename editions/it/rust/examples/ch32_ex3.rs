enum Pagamento {
    Centesimi(u32),
    Bottone,
}

fn descrivi(p: Pagamento) {
    match p {
        Pagamento::Centesimi(n) if n >= 100 => {
            println!("{n} cent: una moneta grossa!");
        }
        Pagamento::Centesimi(n) =>
            println!("{n} cent"),
        Pagamento::Bottone => println!("Un bottone!"),
    }
}

fn main() {
    descrivi(Pagamento::Centesimi(20));
    descrivi(Pagamento::Bottone);
    descrivi(Pagamento::Centesimi(200));
}
