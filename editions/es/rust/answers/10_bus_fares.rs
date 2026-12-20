fn main() {
    let adultos = 3;
    let ninos = 5;
    let tarifa_adulto = 120;
    let tarifa_nino = 60;
    let completo = adultos * tarifa_adulto
        + ninos * tarifa_nino;
    let grupo = (adultos + ninos) * 70;
    println!("Billetes sueltos: {completo} c");
    println!("Billete de grupo: {grupo} c");
    println!("Ahorro: {} c", completo - grupo);
}
