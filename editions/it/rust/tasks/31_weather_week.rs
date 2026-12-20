// MISSIONE: Il meteo della settimana
// PUNTI: 25
// LIBRO: 24
// OBIETTIVO: Trova il giorno più freddo e quello più caldo (come numero del giorno,
// partendo da 1), la media in gradi interi, ed elenca su una riga tutti
// i giorni più caldi della media.
// ATTESO:
// Il più freddo: giorno 2, -1 °C
// Il più caldo: giorno 6, 11 °C
// Media: 4 °C
// Più caldi della media: giorno 3 giorno 4 giorno 5 giorno 6
// FINE
fn main() {
    let temperature = [3, -1, 5, 8, 6, 11, 2];
    let mut somma = 0;
    for i in 0..temperature.len() {
        somma += temperature[i];
    }
    println!("Somma: {somma}");
    // TODO: il più freddo, il più caldo, la media e i giorni più caldi.
}
