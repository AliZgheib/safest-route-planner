export type Member = {
  name: string;
  initials: string;
  // Optional photo. Put a square photo (a PNG with a transparent background looks best) in
  // public/team/ and set the path here, for example "/team/clara-verani.png".
  // Without it the card shows the initials.
  photo?: string;
  // Zoom for the photo inside its circle. Use it to make faces about the same size:
  // above 1 zooms in, below 1 zooms out.
  zoom?: number;
  // What this person works on. Add it once the team has agreed who does what.
  focus?: string[];
};

// In alphabetical order by first name.
export const team: Member[] = [
  { name: "Ali Zgheib", initials: "AZ", photo: "/team/ali-zgheib.png", zoom: 1.05 },
  { name: "Clara Verani", initials: "CV", photo: "/team/clara-verani.png", zoom: 0.92 },
  { name: "Faria Islam", initials: "FI", photo: "/team/faria-islam.png", zoom: 1 },
  { name: "Kap Thang", initials: "KT", photo: "/team/kap-thang.png", zoom: 1.08 },
  { name: "Priyanka Kumari", initials: "PK", photo: "/team/priyanka-kumari.png", zoom: 1 },
];
