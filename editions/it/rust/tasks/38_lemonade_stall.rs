// MISSIONE: Il banco della limonata
// PUNTI: 25
// LIBRO: 30
// OBIETTIVO: Finisci vendi() e rifornisci(), che prendono in prestito il banco con
// &mut. Per vendere servono abbastanza bicchieri; per rifornire servono
// abbastanza soldi. Fai girare il pomeriggio nel main e stampa i
// bicchieri rimasti, i bicchieri venduti e la cassa.
// ATTESO:
// Venduti 4 bicchieri
// Venduti 3 bicchieri
// Ne restano 3, non ne vendo 5
// Non bastano i soldi per rifornire
// Altri 12 bicchieri per 300 c
// Venduti 5 bicchieri
// Venduti 6 bicchieri
// Bicchieri rimasti: 4
// Bicchieri venduti: 18
// Cassa: 600 c
// FINE
struct Banco {
    bicchieri: u32,
    soldi: u32,
    venduti: u32,
}

fn vendi(banco: &mut Banco, richiesti: u32, prezzo: u32) {
    // TODO: vendi solo se ci sono abbastanza bicchieri, e dillo.
    banco.bicchieri -= richiesti;
    banco.soldi += richiesti * prezzo;
    println!("Venduti {richiesti} bicchieri");
}

// TODO: rifornisci(banco, bicchieri, costo)

fn main() {
    let mut banco = Banco { bicchieri: 10, soldi: 0, venduti: 0 };
    vendi(&mut banco, 4, 50);
    vendi(&mut banco, 3, 50);
    // TODO: vendi 5, rifornisci 12 per 400 c, rifornisci 12 per 300 c, vendi 5, vendi 6.
    println!("Bicchieri rimasti: {}", banco.bicchieri);
    println!("Bicchieri venduti: {}", banco.venduti);
    println!("Cassa: {} c", banco.soldi);
}
