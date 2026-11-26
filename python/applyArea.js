// let x = 1;
// function m() {
//   k();
//   let x = 2;
//   function k() {
//     let x = 3;
//     console.log(x);
//   }
//   console.log(x, "m内");
// }

// m();

class Base {
  static count = 0;
  count = 0;
  constructor() {
    this.count += 1;
    Base.count += 1;
  }
}

let a = new Base();
let b = new Base();
let c = new Base();
console.log(a.count);
console.log(b.count);
console.log(c.count);

console.log(Base.count);
