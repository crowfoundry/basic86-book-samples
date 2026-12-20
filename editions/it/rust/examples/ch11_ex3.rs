fn main() {
    let bicchieri = 8;
    let prezzo = 60;
    let costo_bicchiere = 5;
    let incasso = bicchieri * prezzo;
    let spese = bicchieri * costo_bicchiere;
    let guadagno = incasso - spese;
    println!("Incasso {}, spese {}, guadagno {}",
        incasso, spese, guadagno);
}
