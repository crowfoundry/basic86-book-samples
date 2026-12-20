// UZDEVUMS: Vārdu detektīvs
// PUNKTI: 20
// GRĀMATA: 25
// MĒRĶIS: Izpēti teikumu pa vienai rakstzīmei (char): saskaiti burtus (bez
// atstarpēm), patskaņus (a e i o u ā ē ī ū un lielo O) un vārdus, un
// saliec String no katra vārda pirmā burta.
// SAGAIDĀMS:
// Teksts: Opcija otrdienās dzenā pastnieku pa ielu
// Burti: 35
// Patskaņi: 17
// Vārdi: 6
// Pirmie burti: Oodppi
// BEIGAS
fn main() {
    let teksts = String::from("Opcija otrdienās dzenā pastnieku pa ielu");
    let mut burti = 0;
    for c in teksts.chars() {
        if c != ' ' {
            burti += 1;
        }
    }
    println!("Teksts: {teksts}");
    println!("Burti: {burti}");
    // TODO: patskaņi, vārdi un pirmo burtu String.
}
