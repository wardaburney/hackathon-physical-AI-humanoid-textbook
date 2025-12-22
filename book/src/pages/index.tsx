import Chatbot from "../components/Chatbot";
import React, { JSX } from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function Home(): JSX.Element {
  return (
    <Layout title="Physical AI and Humanoid Robotics">
      <main className="heroContainer">
        <h1 className="heroTitle">Physical AI and<br />Humanoid Robotics</h1>
        <p className="heroSubtitle">
          Your journey into the world of robotics starts here.
        </p>

        <Link className="heroButton" to="/docs/intro">
          Start Learning Now
        </Link>

        <div className="cardGrid">
          <div className="featureCard">AI Perception</div>
          <div className="featureCard">Humanoid Motion</div>
          <div className="featureCard">Real-World Robotics</div>
        </div>
      </main>
      <Chatbot/>
    </Layout>
  );
}
