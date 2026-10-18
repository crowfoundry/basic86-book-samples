fn share(all: i32, dogs: i32) -> Result<i32, String> {
    if dogs == 0 {
        let why = "there are no dogs to share with";
        return Err(String::from(why));
    }
    Ok(all / dogs)
}

fn main() {
    match share(12, 3) {
        Ok(each) => println!("Each dog gets {each}."),
        Err(why) => println!("No: {why}."),
    }
    match share(12, 0) {
        Ok(each) => println!("Each dog gets {each}."),
        Err(why) => println!("No: {why}."),
    }
}
