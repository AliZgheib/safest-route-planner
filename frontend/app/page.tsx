import Visualizer from "@/components/Visualizer";

export default function Home() {
  return (
    <main>
      <section className="hero">
        <div className="container">
          <p className="eyebrow">COMP 8700 &middot; Team T02</p>
          <h1>The shortest route is not always the safest.</h1>
          <p className="hero-lead">
            Watch a search algorithm explore a street map where every street has a length and a risk
            score. Pick a goal, run it, and see which route it chooses.
          </p>
          <span className="badge">Mock data</span>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <Visualizer />
        </div>
      </section>
    </main>
  );
}
