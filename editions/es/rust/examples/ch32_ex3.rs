enum Pago {
    Centimos(u32),
    Boton,
}

fn describir(p: Pago) {
    match p {
        Pago::Centimos(n) if n >= 100 => {
            println!("{n} c: ¡una moneda grande!");
        }
        Pago::Centimos(n) => println!("{n} c"),
        Pago::Boton => println!("¡Un botón!"),
    }
}

fn main() {
    describir(Pago::Centimos(20));
    describir(Pago::Boton);
    describir(Pago::Centimos(200));
}
