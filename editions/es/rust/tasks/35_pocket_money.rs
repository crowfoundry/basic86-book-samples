// RETO: La cuenta de la paga
// PUNTOS: 25
// LIBRO: 27
// OBJETIVO: Aplica los cinco cambios con aplicar() y luego imprime un extracto:
// cada cambio como entrada o salida, el total gastado, el mayor gasto y
// el saldo.
// ESPERADO:
// Cuenta de Oskar, empezó con 500 c
// 1. entra 200 c
// 2. sale  150 c
// 3. sale  80 c
// 4. entra 200 c
// 5. sale  320 c
// Gastos: 550 c, el mayor: 320 c
// Saldo: 350 c
// FIN
struct Cuenta {
    dueno: String,
    saldo: i32,
    historial: Vec<i32>,
}

fn aplicar(cuenta: Cuenta, cambio: i32) -> Cuenta {
    let mut ficha = cuenta;
    ficha.saldo += cambio;
    // TODO: apunta el cambio en el historial.
    ficha
}

fn main() {
    let mut cuenta = Cuenta {
        dueno: String::from("Oskar"),
        saldo: 500,
        historial: Vec::new(),
    };
    cuenta = aplicar(cuenta, 200);
    // TODO: luego -150, -80, 200 y -320, y el extracto.
    println!("Cuenta de {}, empezó con 500 c", cuenta.dueno);
    println!("Saldo: {} c", cuenta.saldo);
}
