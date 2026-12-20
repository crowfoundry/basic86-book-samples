fn main() {
    let biscuits = 2;
    let voulu = 3;
    if biscuits >= voulu {
        println!("Assez de biscuits pour Option.");
    } else {
        let manquant = voulu - biscuits;
        println!("Achète encore {manquant} biscuits.");
    }
}
