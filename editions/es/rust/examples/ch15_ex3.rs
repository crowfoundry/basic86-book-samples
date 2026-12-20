fn main() {
    let galletas = 2;
    let pedidos = 3;
    if galletas >= pedidos {
        println!("Hay galletas de sobra para Option.");
    } else {
        let faltan = pedidos - galletas;
        println!("Compra {faltan} galletas más.");
    }
}
