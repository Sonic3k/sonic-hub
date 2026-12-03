/* "Rotation": the mark of a song in his rotation — one that is, or once was, in a list he plays over and over (My list
   through the years, the driving playlists). The same word marks such a list. It stands beside a song on its own page,
   and in a set of songs only when the set holds both kinds (lib/music mixed): where every song has it, it says nothing. */
export default function Rotation() {
  // the space before it is an ordinary one: on a narrow screen the mark may fall to the next line, and starts it flush
  return <>{' '}<i className="mu-rot" title="Có trong những playlist anh nghe thường xuyên">Rotation</i></>;
}
