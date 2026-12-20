fn main() {
    let mut izquierdo = "Laura";
    let mut derecho = "Lina";
    let vaso = izquierdo;
    izquierdo = derecho;
    derecho = vaso;
    println!(
        "izquierdo: {izquierdo}, derecho: {derecho}"
    );
}
