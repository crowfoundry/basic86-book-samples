fn redondear5(centimos: u32) -> u32 {
    (centimos + 2) / 5 * 5
}

fn main() {
    let cestas: [u32; 4] = [118, 241, 99, 300];
    let mut pagado = 0;
    for total in cestas {
        let a_pagar = redondear5(total);
        println!("{total} c -> paga {a_pagar} c");
        pagado += a_pagar;
    }
    println!("Pagado hoy: {pagado} c");
}
