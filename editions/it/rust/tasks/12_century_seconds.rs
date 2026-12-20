// MISSIONE: Un secolo di secondi
// PUNTI: 15
// LIBRO: 13
// OBIETTIVO: Conta i secondi di un anno e di cento anni, supponendo 365 giorni per
// anno e ignorando i bisestili. Il secolo non entra in un i32: scegli un
// tipo che lo contenga.
// ATTESO:
// Un anno: 31536000 secondi
// Un secolo: 3153600000 secondi
// FINE
fn main() {
    let secondi_anno: i32 = 365 * 24 * 60 * 60;
    println!("Un anno: {secondi_anno} secondi");
    // TODO: per un secolo serve un tipo più grande, per tutte e due le scatole.
}
