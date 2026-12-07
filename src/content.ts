import lessonData from './data/lessons.json';
import groupData from './data/groups.json';
export type Photo={id:string;src:string;studySrc?:string;original:string;label:string;width:number;height:number;pin:number[]|null;quiz:boolean;masks?:number[][]};
export type Lesson={id:string;name:string;cranialNumeral?:string;location:string;recognize:string;decode:string;hook:string;aliases:string[];photos:Photo[];source:string;sourceText:string;script:string};
export const lessons=lessonData as Lesson[];
export const groups=groupData;
export type Group=typeof groups[number];
export const lessonFor=(id:string)=>lessons.find(l=>l.id===id)!;
export const groupLessons=(g:Group)=>g.ids.map(lessonFor);
export const imageLessons=(g:Group)=>groupLessons(g).filter(l=>l.photos.some(p=>p.quiz));
export const asset=(p:string)=>`${import.meta.env.BASE_URL}${p}`;
export const checklist='https://content.byui.edu/file/b02a5ea8-b24f-4ee9-a90a-0e775347d747/1/Exam%204%20List%20of%20Terms.pdf';
export const manual='https://content.byui.edu/file/554b0c66-d226-4087-addd-44628b2a85fe/1/Bio%20264%20manual%20cover.html';
export const units=[...new Set(groups.map(g=>g.unit))];

export const lessonLabel=(lesson:Lesson)=>`${lesson.cranialNumeral?lesson.cranialNumeral+'. ':''}${lesson.name}`;
