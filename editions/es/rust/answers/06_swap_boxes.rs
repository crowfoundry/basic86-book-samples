fn main() {
    let mut izquierdo = "Laura";
    let mut derecho = "Oskar";
    println!("Antes: {izquierdo} | {derecho}");
    let auxiliar = izquierdo;
    izquierdo = derecho;
    derecho = auxiliar;
    println!("Después: {izquierdo} | {derecho}");
}
