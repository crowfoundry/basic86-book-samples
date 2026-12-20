fn controlla(tentativo: i32, segreto: i32) {
    if tentativo < segreto {
        println!("{tentativo}: troppo basso");
    } else if tentativo > segreto {
        println!("{tentativo}: troppo alto");
    } else {
        println!("{tentativo}: giusto!");
    }
}

fn main() {
    let segreto = 43;
    controlla(50, segreto);
    controlla(25, segreto);
    controlla(37, segreto);
    controlla(44, segreto);
    controlla(43, segreto);
}
