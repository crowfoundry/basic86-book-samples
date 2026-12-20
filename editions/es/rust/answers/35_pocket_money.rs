struct Cuenta {
    dueno: String,
    saldo: i32,
    historial: Vec<i32>,
}

fn aplicar(cuenta: Cuenta, cambio: i32) -> Cuenta {
    let mut ficha = cuenta;
    ficha.saldo += cambio;
    ficha.historial.push(cambio);
    ficha
}

fn main() {
    let mut cuenta = Cuenta {
        dueno: String::from("Oskar"),
        saldo: 500,
        historial: Vec::new(),
    };
    cuenta = aplicar(cuenta, 200);
    cuenta = aplicar(cuenta, -150);
    cuenta = aplicar(cuenta, -80);
    cuenta = aplicar(cuenta, 200);
    cuenta = aplicar(cuenta, -320);

    println!("Cuenta de {}, empezó con 500 c",
        cuenta.dueno);
    let mut gastado = 0;
    let mut maximo = 0;
    for i in 0..cuenta.historial.len() {
        let cambio = cuenta.historial[i];
        if cambio >= 0 {
            println!("{}. entra {} c", i + 1, cambio);
        } else {
            println!("{}. sale  {} c", i + 1, -cambio);
            gastado -= cambio;
            if -cambio > maximo {
                maximo = -cambio;
            }
        }
    }
    println!(
        "Gastos: {gastado} c, el mayor: {maximo} c"
    );
    println!("Saldo: {} c", cuenta.saldo);
}
