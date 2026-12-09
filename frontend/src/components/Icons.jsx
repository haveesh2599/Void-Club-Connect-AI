import React from "react";
import {BrainCircuit,Code2,Camera,Video,Palette,BarChart3,Database,Globe2,Mic2,Users,Trophy,Music2,HeartHandshake,Cpu,Rocket,PencilRuler} from "lucide-react";
const icons={"Artificial Intelligence":BrainCircuit,"Machine Learning":BrainCircuit,"Coding":Code2,"Python":Code2,"Web Development":Globe2,"Photography":Camera,"Video Editing":Video,"Design":Palette,"Data Science":BarChart3,"Analytics":BarChart3,"SQL":Database,"Public Speaking":Mic2,"Leadership":Users,"Hackathons":Trophy,"Music":Music2,"Volunteering":HeartHandshake,"Robotics":Cpu,"Innovation":Rocket,"UI/UX":PencilRuler,"Content Creation":Video};
export function InterestIcon({label,size=18}){const Icon=icons[label]||Rocket;return <span className="interest-icon"><Icon size={size}/></span>}
