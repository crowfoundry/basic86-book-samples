fn main() {
    let mut kreisais = "Laura";
    let mut labais = "Līna";
    let kruze = kreisais;
    kreisais = labais;
    labais = kruze;
    println!("kreisā: {kreisais}, labā: {labais}");
}
