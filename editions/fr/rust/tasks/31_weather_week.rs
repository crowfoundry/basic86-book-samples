// DÉFI: Une semaine de météo
// POINTS: 25
// LIVRE: 24
// BUT: Trouve le jour le plus froid et le plus chaud (en numéros de jour, à
// partir de 1), la moyenne en degrés entiers, et liste sur une ligne
// tous les jours plus chauds que la moyenne.
// ATTENDU:
// Le plus froid : jour 2 avec -1 °C
// Le plus chaud : jour 6 avec 11 °C
// Moyenne : 4 °C
// Plus chaud que la moyenne : jour 3 jour 4 jour 5 jour 6
// FIN
fn main() {
    let temperatures = [3, -1, 5, 8, 6, 11, 2];
    let mut somme = 0;
    for i in 0..temperatures.len() {
        somme += temperatures[i];
    }
    println!("Somme : {somme}");
    // TODO: le plus froid, le plus chaud, la moyenne et les jours plus chauds.
}
