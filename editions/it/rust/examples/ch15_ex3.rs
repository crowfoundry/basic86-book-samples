fn main() {
    let biscotti = 2;
    let richiesti = 3;
    if biscotti >= richiesti {
        println!("Biscotti sufficienti per Option.");
    } else {
        let mancanti = richiesti - biscotti;
        println!("Compra altri {mancanti} biscotti.");
    }
}
