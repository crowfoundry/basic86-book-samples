fn main() {
    let vasos = 8;
    let precio = 60;
    let gasto_vaso = 5;
    let ingresos = vasos * precio;
    let gastos = vasos * gasto_vaso;
    let ganancia = ingresos - gastos;
    println!("Ingresos {}, gastos {}, ganancia {}",
        ingresos, gastos, ganancia);
}
