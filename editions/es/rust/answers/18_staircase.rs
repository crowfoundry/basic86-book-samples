fn main() {
    let tope = 20;
    let mut paso = 0;
    let mut saltos = 0;
    loop {
        paso += 3;
        if paso == 9 {
            println!("Escalón 9 roto, salta otra vez");
            continue;
        }
        saltos += 1;
        if paso >= tope {
            println!("Arriba en el escalón {paso}");
            break;
        }
        println!("Salto {saltos}: escalón {paso}");
    }
    println!("{saltos} saltos");
}
