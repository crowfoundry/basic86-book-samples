fn comprobar(intento: i32, secreto: i32) {
    if intento < secreto {
        println!("{intento}: demasiado bajo");
    } else if intento > secreto {
        println!("{intento}: demasiado alto");
    } else {
        println!("{intento}: ¡correcto!");
    }
}

fn main() {
    let secreto = 43;
    comprobar(50, secreto);
    comprobar(25, secreto);
    comprobar(37, secreto);
    comprobar(44, secreto);
    comprobar(43, secreto);
}
