fn main() {
    let augstakais = 20;
    let mut solis = 0;
    let mut lecieni = 0;
    loop {
        solis += 3;
        if solis == 9 {
            println!(
                "9. pakāpiens ir salūzis, lec vēlreiz"
            );
            continue;
        }
        lecieni += 1;
        if solis >= augstakais {
            println!("Augšā! Uz {solis}. pakāpiena");
            break;
        }
        println!(
            "{lecieni}. lēciens: {solis}. pakāpiens"
        );
    }
    println!("Lēcieni kopā: {lecieni}");
}
