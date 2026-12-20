fn main() {
    let massimo = 20;
    let mut passo = 0;
    let mut salti = 0;
    loop {
        passo += 3;
        if passo == 9 {
            println!("Gradino 9 rotto, salta ancora");
            continue;
        }
        salti += 1;
        if passo >= massimo {
            println!("In cima al gradino {passo}");
            break;
        }
        println!("Salto {salti}: gradino {passo}");
    }
    println!("{salti} salti");
}
