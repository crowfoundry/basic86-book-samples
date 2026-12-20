// UZDEVUMS: Vārda nozīmītes
// PUNKTI: 20
// GRĀMATA: 28
// MĒRĶIS: nozimite() paņem vārdu un atdod nozīmīti. Uztaisi nozīmītes Laurai un
// Oskaram, pēc tam vēl izvadi Lauras vārdu, un tad atdod Oskara nozīmīti
// jaunam īpašniekam: kastei glabatajs.
// SAGAIDĀMS:
// *** Laura ***
// *** Oskars ***
// Lauras vārds joprojām ir šeit: Laura
// Glabā pulciņš: *** Oskars ***
// BEIGAS
fn nozimite(vards: String) -> String {
    let mut teksts = String::from("*** ");
    teksts.push_str(&vards);
    teksts.push_str(" ***");
    teksts
}

fn main() {
    let pirmais = String::from("Laura");
    let nozimite1 = nozimite(pirmais);
    println!("{nozimite1}");
    // TODO: izvadi šeit arī Lauras vārdu (nozimite() to paņēma: iedod tai kopiju ar clone),
    // tad Oskara nozīmīti un tās jauno īpašnieku.
}
