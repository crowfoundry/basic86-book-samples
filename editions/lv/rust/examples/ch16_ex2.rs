fn main() {
    let temperatura = 17;
    let lietus = true;
    if temperatura < 10 {
        println!("Mētelis.");
    } else if lietus && temperatura < 18 {
        println!("Lietussargs un džemperis.");
    } else if lietus {
        println!("Tikai lietussargs.");
    } else {
        println!("Vienkārši ej.");
    }
}
