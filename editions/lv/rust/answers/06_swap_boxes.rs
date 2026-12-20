fn main() {
    let mut kreisais = "Laura";
    let mut labais = "Oskars";
    println!("Pirms: {kreisais} | {labais}");
    let rezerve = kreisais;
    kreisais = labais;
    labais = rezerve;
    println!("Pēc: {kreisais} | {labais}");
}
